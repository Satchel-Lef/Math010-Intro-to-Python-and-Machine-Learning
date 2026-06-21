'''If UCIMLREPO is not working, copy and paste the code below to import it instead of using the way that the website says to do it.'''

from ucimlrepo import fetch_ucirepo 
import pandas as pd # always do this when working with data.
import numpy as np
import ssl
# Ignore ssl certificate verification
ssl._create_default_https_context = ssl._create_unverified_context