full_dot = '●'
empty_dot = '○'

#CREATE A CHARACTER
def create_character(name, strength, intelligence, charisma):

#CHECK IF THE NAME IS VALID
  
    #check if the name is a string
    if not isinstance(name,str):
        return "The character name should be a string"

    #check if the name is empty
    elif name == "":
        return "The character should have a name"

    #check if the name is not too long
    elif len(name) > 10:
        return "The character name is too long"

    #check if the name is not too short
    elif len(name) < 3:
        return "The character name is too short"

    #check if the name contains spaces  
    elif " " in name:
        return "The character name should not contain spaces"

#CHECK IF STATS ARE VALID

    #check if the stats are integers
    elif not isinstance(strength, int) or not isinstance(intelligence, int) or not isinstance(charisma, int):
        return "All stats should be integers"

    #check if the stats are no less than 1
    elif strength < 1 or intelligence < 1 or charisma < 1:
        return "All stats should be no less than 1"

    #check if the stats are no greater than 4
    elif strength > 4 or intelligence > 4 or charisma > 4:
        return "All stats should be no more than 4"

    #check if the stats sum up to 7
    elif strength + intelligence + charisma != 7:
        return "The character should start with 7 points"

    #if the stats are valid, return the character
    else:
       
       STR_bar = full_dot * strength + empty_dot * (10 - strength)
       INT_bar = full_dot * intelligence + empty_dot * (10 - intelligence)
       CHA_bar = full_dot * charisma + empty_dot * (10 - charisma)

    #return the character
    return name + "\n" + "STR " + STR_bar + "\n" + "INT " + INT_bar + "\n" + "CHA " + CHA_bar