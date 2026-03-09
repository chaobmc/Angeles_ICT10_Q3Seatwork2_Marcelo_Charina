from pyscript import document

def function(event):
    registered_online = document.getElementById("registered").checked
    medical_clearance = document.getElementById("medical").checked 
    gradeSection = document.getElementById("gradeSection").value 

    if registered_online and medical_clearance:  

        if gradeSection == "Yellow":
            team = "Yellow Tigers" 
        elif gradeSection == "Green":
            team = "Green Hornets" 
        elif gradeSection == "Red":
            team = "Red Bulldogs" 
        elif gradeSection == "Blue":
            team = "Blue Bears" 
       
        else:
         team = "Error. Please contact a school administrator." 

        document.getElementById("result").innerHTML = "Congratulations! You are eligible to join the school sports team. Your team is da " + team + "!!!" "<img src='SILLY.PNG' width='150'>"

    else:
        if not registered_online and not medical_clearance:
            document.getElementById("result").innerHTML = "You are not eligible. Please register online and secure medical clearance."
        elif not registered_online:
            document.getElementById("result").innerHTML = "You are not eligible. Please register online."
        elif not medical_clearance:
            document.getElementById("result").innerHTML = "You are not eligible. Please secure medical clearance."
        else:
            document.getElementById("result").innerHTML = "You are not eligible to join the Intramurals."



