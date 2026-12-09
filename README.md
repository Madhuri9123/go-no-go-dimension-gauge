# Go/No-Go Dimension Gauge

## Project Description

Go/No-Go Dimension Gauge is an offline Python desktop application that checks whether a measured sample is within a user-defined minimum and maximum tolerance range.

The application displays a clear GO or NO-GO inspection result using a visual gauge.

## Features

- Enter minimum permitted measurement.
- Enter maximum permitted measurement.
- Enter a sample measurement.
- Check whether the sample passes or fails.
- Display a visual measurement gauge.
- Show the difference when a measurement is outside the permitted range.
- Validate incorrect and invalid inputs.
- Reset the application.
- Works completely offline.

## Example

Minimum: 9.80 mm

Maximum: 10.20 mm

Sample: 10.00 mm

Result: GO – PASS

## Technologies Used

- Python 3
- Tkinter
- Standard Python libraries

## Project Structure

```text
03_Go_No_Go_Dimension_Gauge/
├── main.py
├── README.md
└── IBM_BOB.md
```

## Requirements

- Python 3 installed.
- Visual Studio Code or another Python editor.
- Tkinter available with the Python installation.
- No external libraries or internet connection required.

## How to Run

1. Open the project folder in VS Code.
2. Open Terminal → New Terminal.
3. Run:

```powershell
python main.py
```

4. The Go/No-Go Dimension Gauge window will open.

## How to Use

1. Enter the minimum permitted measurement.
2. Enter the maximum permitted measurement.
3. Enter the measured sample value.
4. Click **Check Measurement**.
5. Review the GO or NO-GO result.
6. Click **Reset** to start again.

## Offline Usage

All calculations are performed locally. The application does not use APIs, databases, or external services.

## Disclaimer

This application is an educational measurement simulator. It is not a certified industrial inspection instrument.