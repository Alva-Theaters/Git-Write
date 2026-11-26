# Git-Write
Use Git to Track Screenplay Changes

Tracking changes on screenplays between collaborators SUCKS. But do you know where this doesn't suck? Git. We should be able to use Git to track changes on screenplays. 

## Behold! 
A parser program that you import into a python script. Simply define character functions and make characters talk by saying:

```python

from git-write import GitWrite

script = Screenplay("My Movie")
kevin = script.character("Kevin")
sarah = script.character("Sarah")

script.scene("int. kevin's kitchen - night")
script.action("Kevin stares at a cold cup of coffee.")
kevin("This is what Kevin says.", "Eloquently", type='VO')
sarah("Who are you talking to?")
script.transition("CUT TO:")

script.save()   # writes My_Movie.fdx
```
