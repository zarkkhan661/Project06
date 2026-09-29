import json
import os

from models.task import Task


class Storage:


    def __init__(self,
                 file_path="data/tasks.json"):

        self.file_path = file_path


    def load_tasks(self):

        tasks = []

        try:

            if not os.path.exists(self.file_path):
                return []

            with open(
                    self.file_path,
                    "r",
                    encoding="utf-8"
            ) as file:

                data = json.load(file)

                for item in data:
                    tasks.append(
                        Task.from_dict(item)
                    )

        except json.JSONDecodeError:

            print("JSON decoding error.")

        except Exception as e:

            print("Error loading tasks:", e)

        return tasks


    def save_tasks(self, tasks):

        try:

            with open(
                    self.file_path,
                    "w",
                    encoding="utf-8"
            ) as file:

                json.dump(

                    [task.to_dict()
                     for task in tasks],

                    file,

                    indent=4

                )

        except Exception as e:

            print("Error saving tasks:", e)