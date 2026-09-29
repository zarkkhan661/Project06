import re

from datetime import datetime
from datetime import timedelta


class Parser:


    def parse(self, text):

        title = text

        date = self.extract_date(text)

        time = self.extract_time(text)

        title = self.clean_title(title)

        return {

            "title": title,

            "date": date,

            "time": time

        }


    def extract_time(self, text):

        pattern = r'(\d{1,2})\s*(am|pm)'


        match = re.search(

            pattern,

            text,

            re.IGNORECASE

        )


        if match:

            hour = int(

                match.group(1)

            )

            period = match.group(2).lower()


            if period == "pm" and hour != 12:
                hour += 12


            return f"{hour:02d}:00"


        return "23:59"



    def extract_date(self, text):


        text = text.lower()


        today = datetime.today()


        if "tomorrow" in text:

            return (

                today +
                timedelta(days=1)

            ).strftime("%Y-%m-%d")



        weekdays = {

            "monday": 0,
            "tuesday": 1,
            "wednesday": 2,
            "thursday": 3,
            "friday": 4,
            "saturday": 5,
            "sunday": 6

        }


        pattern = r'next\s+(monday|tuesday|wednesday|thursday|friday|saturday|sunday)'


        match = re.search(

            pattern,

            text

        )


        if match:


            target = weekdays[

                match.group(1)

            ]


            days_ahead = (

                    target -
                    today.weekday()

            )


            if days_ahead <= 0:

                days_ahead += 7


            return (

                    today +
                    timedelta(

                        days=days_ahead

                    )

            ).strftime(

                "%Y-%m-%d"

            )



        pattern = r'(\d{2}/\d{2}/\d{4})'


        match = re.search(

            pattern,

            text

        )


        if match:


            try:


                date = datetime.strptime(

                    match.group(1),

                    "%d/%m/%Y"

                )


                return date.strftime(

                    "%Y-%m-%d"

                )


            except:


                pass



        return today.strftime(

            "%Y-%m-%d"

        )



    def clean_title(self, text):



        remove_patterns = [

            r'tomorrow',

            r'next\s+\w+',

            r'\d{2}/\d{2}/\d{4}',

            r'\d+\s*(am|pm)',

            r'at'

        ]


        for pattern in remove_patterns:


            text = re.sub(

                pattern,

                '',

                text,

                flags=re.IGNORECASE

            )


        return text.strip()