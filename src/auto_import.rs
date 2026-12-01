//! Auto-generated file by build script, do not edit!
#[path = "y2025/mod.rs"]
pub mod y2025;
#[path = "y2024/mod.rs"]
pub mod y2024;
#[path = "y2023/mod.rs"]
pub mod y2023;
#[path = "y2026/mod.rs"]
pub mod y2026;
/// Selects the function for the given year, day, and part
pub fn select_function(
    year: u32,
    day: u32,
    part: u32,
) -> Result<fn(String) -> String, String> {
    match year {
        2025 => Ok(y2025::select_function(day, part)?),
        2024 => Ok(y2024::select_function(day, part)?),
        2023 => Ok(y2023::select_function(day, part)?),
        2026 => Ok(y2026::select_function(day, part)?),
        _ => Err("Invalid year!".into()),
    }
}
