//! Process-lifetime intern for `receipt-ledger`'s `&'static str` labels.
//!
//! `Receipt::actor` and `Receipt::action_kind` are `'static`. The organ
//! accepts owned labels from callers and intern-leaks each distinct string
//! once. This is a prototype intern, not a production allocator.

use std::collections::BTreeMap;

/// Intern table: each distinct label is leaked once and reused.
#[derive(Debug, Default)]
pub struct Intern {
    map: BTreeMap<String, &'static str>,
}

impl Intern {
    /// Empty intern table.
    pub fn new() -> Self {
        Self {
            map: BTreeMap::new(),
        }
    }

    /// Return a `'static` copy of `s`, leaking at most once per distinct value.
    pub fn intern(&mut self, s: &str) -> &'static str {
        if let Some(existing) = self.map.get(s) {
            return existing;
        }
        let leaked: &'static str = Box::leak(s.to_string().into_boxed_str());
        self.map.insert(s.to_string(), leaked);
        leaked
    }
}
