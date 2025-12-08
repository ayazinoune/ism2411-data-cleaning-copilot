What Copilot generated:
I used GitHub Copilot to help generate functions for my data cleaning. The load_data() and clean_column_names(). I prompted it by typing the first part and then it just auto generated the rest so I hit tab.
What I modified:
I added .str.strip() and removed '' for "". I did this to remove whitespaces and replace spaces with underscores.
What I learned:
I learned about the small inconsistincies within data sets like extra space, weird capitilization, missing values, and wrong numbers. Pandas offers good tools for cleaning. I learned the hard way that you have to pay attention to the dataset because sometimes errors occur when running. Copilot showed me the importance of responsibly utilizing AI. I would have just hit tab but I was reminded to change it up and not blindly follow it. Copilot is good for efficiency but needs human overview to adjust the code.