"""Ideal drivetrain and steering geometry; no dynamic or load model."""
import math


def speed_kmh(rpm: float, wheel_diameter_mm: float, final_ratio: float = 1.0) -> float:
    """Final ratio = motor output rpm / wheel rpm. Result is ideal no-load speed."""
    if rpm < 0 or wheel_diameter_mm <= 0 or final_ratio <= 0:
        raise ValueError("Invalid drivetrain inputs")
    return math.pi * wheel_diameter_mm / 1000 * rpm / (60 * final_ratio) * 3.6


def ackermann_outer_deg(inner_deg: float, wheelbase_mm: float, track_mm: float) -> float:
    """Ideal low-speed outer wheel angle, assuming pure rolling and rigid geometry."""
    if not 0 < inner_deg < 90 or wheelbase_mm <= 0 or track_mm <= 0:
        raise ValueError("Invalid steering inputs")
    inner = math.radians(inner_deg)
    return math.degrees(math.atan(1 / (1 / math.tan(inner) + track_mm / wheelbase_mm)))


if __name__ == "__main__":
    print(f"Ideal no-load speed: {speed_kmh(400, 70):.2f} km/h")
    print(f"Ideal outer angle at 35° inner: {ackermann_outer_deg(35, 260, 190):.2f}°")
    print("Preliminary geometry only; loaded performance not predicted.")
