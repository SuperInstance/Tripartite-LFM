fn main() {
    // Headless control: construct an App with no window/audio/render plugins.
    let _app = bevy::app::App::new();
    println!("bevy-min-control: bevy meta-crate default-features=false compiled and App::new() constructed");
}
