import requests
from datetime import datetime


class HolidayAPI:

    BASE_URL = "https://date.nager.at/api/v3/PublicHolidays"

    def is_holiday(self, date_string, country="DE"):
        try:

            year = datetime.strptime(
                date_string,
                "%Y-%m-%d"
            ).year

            url = f"{self.BASE_URL}/{year}/{country}"

            response = requests.get(
                url,
                timeout=10
            )

            response.raise_for_status()

            holidays = response.json()

            for holiday in holidays:

                if holiday["date"] == date_string:
                    return True, holiday["name"]

            return False, ""

        except requests.RequestException:

            return False, ""

        except Exception:

            return False, ""