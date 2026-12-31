//! Closed JSON reader and canonical writer for cert rows.
//!
//! Canonical form: object keys sorted lexicographically, no insignificant
//! whitespace, decimal integers, arrays of integers, strings with no
//! escape sequences. The verifier accepts a presented document only when
//! it is byte-identical to that canonical export.

/// A JSON value limited to the shapes a cert row uses.
#[derive(Clone, Debug, PartialEq, Eq)]
pub enum Json {
    /// Decimal integer.
    Int(i64),
    /// String with no escapes.
    Str(String),
    /// Array of integers.
    IntArray(Vec<i64>),
    /// Object. Canonical export sorts by key.
    Obj(Vec<(String, Json)>),
}

/// Parse one JSON value. Surrounding whitespace is accepted here; the
/// caller still requires the original bytes to equal the canonical export.
pub fn parse(text: &str) -> Option<Json> {
    let bytes = text.as_bytes();
    let mut i = 0;
    skip_ws(bytes, &mut i);
    let value = parse_value(bytes, &mut i)?;
    skip_ws(bytes, &mut i);
    if i != bytes.len() {
        return None;
    }
    Some(value)
}

/// Canonical export of `value`.
pub fn canonical(value: &Json) -> String {
    let mut out = String::new();
    write_canonical(value, &mut out);
    out
}

fn write_canonical(value: &Json, out: &mut String) {
    match value {
        Json::Int(n) => out.push_str(&n.to_string()),
        Json::Str(s) => {
            out.push('"');
            out.push_str(s);
            out.push('"');
        }
        Json::IntArray(items) => {
            out.push('[');
            for (i, n) in items.iter().enumerate() {
                if i > 0 {
                    out.push(',');
                }
                out.push_str(&n.to_string());
            }
            out.push(']');
        }
        Json::Obj(pairs) => {
            let mut keys: Vec<&(String, Json)> = pairs.iter().collect();
            keys.sort_by(|a, b| a.0.cmp(&b.0));
            out.push('{');
            for (i, (k, v)) in keys.iter().enumerate() {
                if i > 0 {
                    out.push(',');
                }
                out.push('"');
                out.push_str(k);
                out.push('"');
                out.push(':');
                write_canonical(v, out);
            }
            out.push('}');
        }
    }
}

fn skip_ws(bytes: &[u8], i: &mut usize) {
    while *i < bytes.len() && matches!(bytes[*i], b' ' | b'\n' | b'\r' | b'\t') {
        *i += 1;
    }
}

fn parse_value(bytes: &[u8], i: &mut usize) -> Option<Json> {
    skip_ws(bytes, i);
    let b = *bytes.get(*i)?;
    match b {
        b'{' => parse_obj(bytes, i),
        b'[' => parse_array(bytes, i),
        b'"' => parse_str(bytes, i).map(Json::Str),
        b'-' | b'0'..=b'9' => parse_int(bytes, i).map(Json::Int),
        _ => None,
    }
}

fn parse_obj(bytes: &[u8], i: &mut usize) -> Option<Json> {
    *i += 1;
    skip_ws(bytes, i);
    let mut pairs = Vec::new();
    if bytes.get(*i) == Some(&b'}') {
        *i += 1;
        return Some(Json::Obj(pairs));
    }
    loop {
        skip_ws(bytes, i);
        let key = parse_str(bytes, i)?;
        if pairs.iter().any(|(k, _)| k == &key) {
            return None;
        }
        skip_ws(bytes, i);
        if bytes.get(*i) != Some(&b':') {
            return None;
        }
        *i += 1;
        let value = parse_value(bytes, i)?;
        pairs.push((key, value));
        skip_ws(bytes, i);
        match bytes.get(*i) {
            Some(&b',') => {
                *i += 1;
            }
            Some(&b'}') => {
                *i += 1;
                return Some(Json::Obj(pairs));
            }
            _ => return None,
        }
    }
}

fn parse_array(bytes: &[u8], i: &mut usize) -> Option<Json> {
    *i += 1;
    skip_ws(bytes, i);
    let mut items = Vec::new();
    if bytes.get(*i) == Some(&b']') {
        *i += 1;
        return Some(Json::IntArray(items));
    }
    loop {
        skip_ws(bytes, i);
        items.push(parse_int(bytes, i)?);
        skip_ws(bytes, i);
        match bytes.get(*i) {
            Some(&b',') => {
                *i += 1;
            }
            Some(&b']') => {
                *i += 1;
                return Some(Json::IntArray(items));
            }
            _ => return None,
        }
    }
}

fn parse_str(bytes: &[u8], i: &mut usize) -> Option<String> {
    if bytes.get(*i) != Some(&b'"') {
        return None;
    }
    *i += 1;
    let start = *i;
    while *i < bytes.len() {
        let b = bytes[*i];
        if b == b'"' {
            let s = std::str::from_utf8(&bytes[start..*i]).ok()?.to_string();
            *i += 1;
            return Some(s);
        }
        if b == b'\\' || b < 0x20 {
            return None;
        }
        *i += 1;
    }
    None
}

fn parse_int(bytes: &[u8], i: &mut usize) -> Option<i64> {
    let start = *i;
    if bytes.get(*i) == Some(&b'-') {
        *i += 1;
    }
    let digits_start = *i;
    if bytes.get(*i) == Some(&b'0') {
        *i += 1;
        if matches!(bytes.get(*i), Some(b'0'..=b'9')) {
            return None;
        }
    } else {
        if !matches!(bytes.get(*i), Some(b'1'..=b'9')) {
            return None;
        }
        *i += 1;
        while matches!(bytes.get(*i), Some(b'0'..=b'9')) {
            *i += 1;
        }
    }
    if *i == digits_start {
        return None;
    }
    let text = std::str::from_utf8(&bytes[start..*i]).ok()?;
    text.parse::<i64>().ok()
}

/// Look up a key in an object.
pub fn obj_get<'a>(value: &'a Json, key: &str) -> Option<&'a Json> {
    match value {
        Json::Obj(pairs) => pairs.iter().find(|(k, _)| k == key).map(|(_, v)| v),
        _ => None,
    }
}

/// Object keys, in the order they were parsed.
pub fn obj_keys(value: &Json) -> Option<Vec<&str>> {
    match value {
        Json::Obj(pairs) => Some(pairs.iter().map(|(k, _)| k.as_str()).collect()),
        _ => None,
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn canonical_sorts_keys_and_drops_space() {
        let parsed = parse("{ \"value\": 215, \"index\": 0 }").unwrap();
        assert_eq!(canonical(&parsed), "{\"index\":0,\"value\":215}");
    }

    #[test]
    fn rejects_duplicate_keys_and_leading_zero() {
        assert!(parse("{\"a\":1,\"a\":2}").is_none());
        assert!(parse("01").is_none());
    }
}
