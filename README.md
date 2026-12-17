
Technical Documentation – Daily Planner

1. Project Overview

The Daily Planner is a desktop application developed using Python. It was created to help users organize their daily activities, manage their time, and remember important tasks. The application allows users to create and manage a daily schedule and receive notifications when it is time to complete an activity.

2. Technologies Used

The project uses the following Python libraries:

- Tkinter: Used to create the graphical user interface, including windows, buttons, labels, and input fields.
- Messagebox: Used to display reminders and error messages.
- Datetime: Used to get the current date and time and compare them with scheduled activities.
- Plyer: Used to send desktop notifications on supported operating systems.

3. Application Features

The application includes the following features:

- Displays a predefined daily schedule.
- Allows users to add new activities and choose their times.
- Allows users to delete activities from the schedule.
- Checks user input to prevent invalid times and duplicate entries.
- Sends desktop notifications when it is time for a scheduled activity.
- Provides START and STOP buttons to control the reminder system.

4. How the Application Works

When the application opens, users are presented with a daily schedule containing predefined activities.

To add a new activity, users enter a time and an activity name in the input fields. The application checks the information before adding it to the schedule. If the time is invalid, the activity name is empty, or the selected time is already in use, an error message is displayed.

After clicking START, the application begins checking the current time every 10 seconds. When the current time matches a scheduled activity, a desktop notification and a reminder message appear.

Users can stop the reminder system at any time by clicking STOP.

5. Main Functions

The application is divided into several functions, each responsible for a specific task:

- refresh(): Updates the schedule displayed in the application.
- add_task(): Adds new activities after checking the user's input.
- delete_task(): Removes an activity from the schedule.
- send_notification(): Sends a desktop notification using Plyer.
- check_reminders(): Checks the current time and displays reminders when needed.
- start(): Activates the reminder system.
- stop(): Stops the reminder system.

6. Limitations and Future Improvements

Currently, activities are stored in memory and are not saved after the application is closed. The reminder system also works only while the application is running.

Possible future improvements include adding a database to save activities permanently, allowing users to edit existing tasks, and introducing a calendar for planning activities on different days.

7. Conclusion

The Daily Planner provides a simple way to organize everyday activities and manage time more effectively. Developing this application helped me gain practical experience with Python, especially with graphical interfaces, functions, dictionaries, input validation, and desktop notifications.

Although the application currently focuses on basic scheduling and reminders, it has potential for further development and additional features.# python-daily-planner
