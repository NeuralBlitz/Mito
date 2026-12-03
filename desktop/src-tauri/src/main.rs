#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]

fn main() {
    // The native command handlers are defined in lib.rs.
    mito_desktop_lib::run();
}
