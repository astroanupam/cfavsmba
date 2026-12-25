"""Optional Swiss Ephemeris adapter boundary.

This module intentionally does not silently calculate charts using approximate astronomy.
Production integration must install a correctly licensed pyswisseph/Swiss Ephemeris build,
configure ephemeris files, timezone/place validation, and test against a trusted reference
such as JHora for the selected settings. The core career engine accepts validated chart data.
"""
class EphemerisNotConfigured(RuntimeError): pass

def calculate_chart(*, birth_datetime, latitude: float, longitude: float, ayanamsha: str = "Lahiri"):
    try:
        import swisseph as swe  # type: ignore
    except ImportError as exc:
        raise EphemerisNotConfigured("Swiss Ephemeris adapter is not installed. Supply validated chart inputs or configure a licensed ephemeris deployment.") from exc
    raise EphemerisNotConfigured("Adapter interface is reserved: implement and validate timezone, Julian day, sidereal mode, houses and divisional charts before enabling production calculations.")
