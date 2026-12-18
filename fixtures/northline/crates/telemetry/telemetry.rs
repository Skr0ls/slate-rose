#[derive(Debug)]
struct Position {
    latitude: f64,
    longitude: f64,
}

impl Position {
    fn is_valid(&self) -> bool {
        let north_south = (-90.0..=90.0).contains(&self.latitude);
        let east_west = (-180.0..=180.0).contains(&self.longitude);
        north_south && east_west
    }
}

struct Telemetry {
    train: &'static str,
    position: Position,
    delay_minutes: u32,
}

fn main() {
    let report = Telemetry {
        train: "NL204",
        position: Position {
            latitude: 60.39,
            longitude: 5.32,
        },
        delay_minutes: 7,
    };

    assert!(report.position.is_valid());
    println!("{}: {:?}", report.train, report.position);
    println!("Delay: {} minutes", report.delay_minutes);
}

#[test]
fn validates_coordinates() {
    let valid = |latitude, longitude| {
        Position {
            latitude,
            longitude,
        }
        .is_valid()
    };
    assert!(valid(90.0, -180.0));
    assert!(!valid(91.0, 5.0));
    assert!(!valid(60.0, f64::NAN));
}
