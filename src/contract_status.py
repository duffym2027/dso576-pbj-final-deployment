"""Helen's R1.1: presentation only; zero is distinct from unavailable evidence."""
import math
from src.config import QUARTERS

STATUS_HELP=('Zero reported contract hours means exactly zero RN + LPN/LVN + CNA contract hours '
             'across valid observed days in that quarter. Unavailable is not zero. '
             'Positive hours remain positive even when HPRD rounds to 0.000. '
             'Zero reported use does not prove no staffing need or complete reporting.')


def contract_status(hours,resident_days):
    if (hours is None or resident_days is None or not math.isfinite(hours)
            or not math.isfinite(resident_days) or hours<0 or resident_days<=0):
        return 'Unavailable'
    return 'Zero reported contract hours' if hours==0 else 'Positive reported contract hours'


def status_fields(row):
    return {f'contract_status_{q}':contract_status(row[f'contract_hours_{q}'],row[f'resident_days_{q}']) for q in QUARTERS}
