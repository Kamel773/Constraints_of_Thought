from cadquery import cq

def create_part():
    # Create the initial rectangle
    s = cq.Workplane("XY").rect(0.03547, 1.27689).extrude(0.14188)
    
    # Sketch two symmetric rectangles
    s1 = cq.Workplane("XY").rect(0.03547, 0.5677508).extrude(-0.094585)
    s2 = s1.translate((0, 0.5677508 + 0.047292, 0))
    
    # Position the rectangles to create holes
    hole1 = s1.translate((0.03547 / 2 - 0.03547 / 2, 1.27689 / 2 - 0.5677508 / 2 - 0.047292 / 2, 0))
    hole2 = s2.translate((0.03547 / 2 - 0.03547 / 2, 1.27689 / 2 + 0.5677508 / 2 + 0.047292 / 2, 0))
    
    # Cut the holes from the initial rectangle
    result = s.cut(hole1).cut(hole2)
    
    # Translate the final part
    final_part = result.translate((0, 0.111555, -0.14188 / 2))
    
    return final_part

# Save the output as an STL file
result = create_part()
result.val().exportStl("ToT.stl")