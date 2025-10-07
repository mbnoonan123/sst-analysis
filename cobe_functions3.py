# cobe_functions.py

from netCDF4 import Dataset
import numpy as np

def read_latest_sst(nc_file):
    """
    Reads the latest time slice of SST data from the provided NetCDF file.

    Parameters:
        nc_file (str): Path to the NetCDF file.

    Returns:
        np.ndarray: 2D array of SST for the latest time step.
    """
    with Dataset(nc_file, mode='r') as ds:
        sst = ds.variables['sst']
        latest_sst = sst[-1, :, :]  # last time slice
        # Handle masked arrays by filling missing values with NaN
        return latest_sst.filled(np.nan) if hasattr(latest_sst, 'filled') else latest_sst
def get_sst_timeseries_at_location(nc_file, lat, lon):
    """
    Reads the full SST time series at the nearest latitude and longitude from the NetCDF file.

    Parameters:
        nc_file (str): Path to the NetCDF file.
        lat (float): Latitude in degrees.
        lon (float): Longitude in degrees.

    Returns:
        np.ndarray: 1D array of SST values over time at the nearest grid point.
    """
    with Dataset(nc_file, mode='r') as ds:
        sst = ds.variables['sst'][:]  # shape (time, lat, lon)
        lats = ds.variables['lat'][:]
        lons = ds.variables['lon'][:]

        # Find nearest lat/lon indices
        lat_idx = (np.abs(lats - lat)).argmin()
        lon_idx = (np.abs(lons - lon)).argmin()

        # Extract time series at the grid point
        sst_timeseries = sst[:, lat_idx, lon_idx]

        # Handle masked arrays (fill missing with NaN)
        if hasattr(sst_timeseries, 'filled'):
            sst_timeseries = sst_timeseries.filled(np.nan)

        return np.array(sst_timeseries)

from datetime import datetime, timedelta
from netCDF4 import Dataset
import numpy as np

def load_time(nc_file):
    """
    Loads the time variable from the NetCDF file and converts it to Python datetime objects.

    Parameters:
        nc_file (str): Path to the NetCDF file.

    Returns:
        list of datetime.datetime: Dates corresponding to the SST time steps.
    """
    with Dataset(nc_file, mode='r') as ds:
        time_var = ds.variables['time'][:]  # time in days since 1891-01-01
        base_date = datetime(1891, 1, 1)
        time_datetimes = [base_date + timedelta(days=float(t)) for t in time_var]

    return time_datetimes










