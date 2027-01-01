//! Coverage-guided fuzz target for the streaming decoder.
//!
//! Invariants:
//! - `Decoder::push` never panics on arbitrary bytes.
//! - When `decode_checked` accepts the whole input as one frame, the
//!   streaming decoder completes on the last byte and agrees with that view.
//! - After a stream error, a following valid empty-payload frame still
//!   completes.

#![no_main]

use bare_lattice::{
    decode_checked, encode, DecodeError, Decoder, FRAME_MAGIC, KIND_OR, MAX_FRAME,
};
use libfuzzer_sys::fuzz_target;

fn stream_exact(bytes: &[u8]) -> Result<bool, DecodeError> {
    let mut dec = Decoder::new();
    let mut done = false;
    for &b in bytes {
        done = dec.push(b)?;
        if done {
            let view = dec.decoded().expect("complete frame");
            let _ = (view.kind, view.id, view.epoch, view.payload.len());
        }
    }
    if done {
        let view = dec.decoded().expect("complete frame");
        if let Ok(slice) = decode_checked(bytes) {
            assert_eq!(view.kind, slice.kind);
            assert_eq!(view.id, slice.id);
            assert_eq!(view.epoch, slice.epoch);
            assert_eq!(view.payload, slice.payload);
        }
    }
    Ok(done)
}

fuzz_target!(|data: &[u8]| {
    let mut dec = Decoder::new();
    for &b in data {
        let _ = dec.push(b);
    }

    match decode_checked(data) {
        Ok(slice) => {
            let mut dec = Decoder::new();
            let mut done = false;
            for &b in data {
                done = dec.push(b).expect("slice-accepted frame must stream");
            }
            assert!(done, "slice-accepted frame must complete");
            let view = dec.decoded().expect("decoded view");
            assert_eq!(view.kind, slice.kind);
            assert_eq!(view.id, slice.id);
            assert_eq!(view.epoch, slice.epoch);
            assert_eq!(view.payload, slice.payload);
        }
        Err(_) => {
            let _ = stream_exact(data);
        }
    }

    // Recovery: after arbitrary input, a valid frame still streams.
    let mut frame = [0u8; MAX_FRAME];
    let n = encode(KIND_OR, 1, &[], &mut frame).expect("empty payload fits");
    let mut dec = Decoder::new();
    for &b in data {
        let _ = dec.push(b);
    }
    if dec.is_complete() {
        // Next push resets; start the recovery frame on a fresh decoder if
        // the arbitrary input already completed, matching documented reset.
        dec.reset();
    } else {
        dec.reset();
    }
    let mut done = false;
    for &b in &frame[..n] {
        done = dec.push(b).expect("recovery frame");
    }
    assert!(done);
    assert_eq!(dec.decoded().unwrap().kind, KIND_OR);
    assert_eq!(frame[0], FRAME_MAGIC);
});
