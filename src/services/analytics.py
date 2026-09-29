from datetime import datetime


class Analytics:

    def completed_tasks(self, tasks):

        return sum(

            task.completed

            for task in tasks

        )


    def pending_tasks(self, tasks):

        return sum(

            not task.completed

            for task in tasks

        )


    def completion_rate(self, tasks):

        if len(tasks) == 0:

            return 0


        completed = self.completed_tasks(tasks)


        return round(

            completed / len(tasks) * 100,

            2

        )


    def overdue_tasks(self, tasks):

        overdue = []

        today = datetime.today()


        for task in tasks:


            if task.completed:
                continue


            try:


                due = datetime.strptime(

                    task.due_date,

                    "%Y-%m-%d"

                )


                if due < today:

                    overdue.append(task)


            except:

                pass


        return overdue



    def priority_distribution(

            self,

            tasks

    ):


        stats = {

            "Low": 0,

            "Medium": 0,

            "High": 0,

            "Urgent": 0

        }


        for task in tasks:


            if task.priority in stats:

                stats[task.priority] += 1


        return stats