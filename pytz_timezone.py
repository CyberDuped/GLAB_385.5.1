# Time Zone Conversion w/Pytz

import pytz
from datetime import datetime

# Create a function with pytz to convert timezones
# Accepts 3 parameters: dt - the date/time, from_tz- for current tz, to_tz- timezone to convert time too

def convert_time_zone(dt, from_tz, to_tz):
    # Create timezone objects
    # taking tz string and creating special tz object with pytz
    from_tz = pytz.timezone(from_tz)
    to_tz = pytz.timezone(to_tz)

    # Convert the datetime object to the 'from_tz' timezone (if necessary)
    dt = dt.replace(tzinfo=from_tz) 

    # Convert the datetime object to the 'to_tz' timezone
    dt = dt.astimezone(to_tz)

    return dt

#------------------------------------------------------------------------
# Using created function
today_datetime = datetime.now()

from_timezone = 'US/Eastern'

to_timezone = 'Australia/Melbourne' 

converted_time = convert_time_zone(today_datetime, from_timezone, to_timezone)
print(converted_time)