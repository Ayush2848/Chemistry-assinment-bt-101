# Wavelength to frequency and wavenumber (IR spectroscopy)
c = 2.998e8  # speed of light (m/s)
wavelength = float(input("Enter wavelength (micrometres): "))
if wavelength > 0:
    wavelength_m = wavelength * 1e-6  # micrometres to metres
    frequency = c / wavelength_m      # in Hz
    wavenumber = 10000 / wavelength   # in cm^-1 (1 cm = 10000 micrometres)
    print(f"Frequency: {frequency:.3e} Hz")
    print(f"Wavenumber: {wavenumber:.2f} cm^-1")
else:
    print("Wavelength must be greater than zero")
