# Data Recovery Project

This project is a simple JPEG file carver that recovers JPEG images from a raw drive image.

## Files

- `datarecovery.py`: The main script for recovering JPEG images.
- `fakeDrive.py`: A script to create a fake drive image with embedded JPEGs for testing.

## Requirements

Install the required packages using:

```
pip install -r requirements.txt
```

## Usage

To recover images from a drive:

```
python datarecovery.py <drive_path> <output_directory>
```

Replace `<drive_path>` with the path to the raw drive image and `<output_directory>` with where you want to save the recovered images.

To create a fake drive for testing:

```
python fakeDrive.py
```

This creates `fake_drive.img` which you can use to test the recovery script.