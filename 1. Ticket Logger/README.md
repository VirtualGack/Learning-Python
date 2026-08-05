~.# PURPOSE #.~
A tool for learning python.
function is to request information from user to about an issue they are facing, then take that information and add it with a ticket number and priority in a text file for now.

~.# FEATURES #.~
Get input from user for details and breakdown of issue.
have text document which can be searched for tickets to be completed.

~.# HOW TO USE #.~
User: launch ticket_logger.py -> follow on screen instructions and submit.
    L = low, M = medium, H = high.

Support: Read tickets.txt to find user issues and provide solutions
    - can search with ctrl + f to find tickets based on priority or specific ticket number.

~.# TEST CASES #.~
found in tickets.txt

~.# WHAT WAS LEARNED #.~
    - setting variables using input
    - ensuring variables are validated for correct information
    - opening, reading and appending other files
    - incrementing variables upon function completion
    - setting a loop for continuous activity

    ~.# FUTURE THOUGHTS #.~
Would be best to add a database where each ticket can be viewed individually instead of a long text file.
current setup would mean if a ticket was removed (after completion for example) then a new ticket would have the same ID as a previous ticket.
email a summary of the ticket with a letter of 'we are on it' to the users email.
add email validation and less rigidity for L,M,H in priority.
GUI or web app down the track for easier user access. ( replace priority input with buttons, could add dropdown for selecting location etc..)