from datetime import datetime


def generate_task_id(tasks):


    if not tasks:

        return 1


    return max(

        task.task_id

        for task in tasks

    ) + 1



def format_date(date_string):


    try:


        date = datetime.strptime(

            date_string,

            "%Y-%m-%d"

        )


        return date.strftime(

            "%d/%m/%Y"

        )


    except:


        return date_string




def validate_priority(priority):


    priorities = [

        "Low",

        "Medium",

        "High",

        "Urgent"

    ]


    return priority in priorities