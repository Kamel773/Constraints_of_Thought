from cadquery import cq

def create_plate():
    # Step 1: Create a rectangular base plate with specified dimensions.
    plate = cq.Workplane("XY").rect(1.16102, 0.0729).extrude(1.5)
    
    # Step 2-3: Position the left and right holes with specified offsets from the edges and top of the rectangle.
    left_hole_x = 0.252909
    left_hole_y = 0.595655
    right_hole_x = 1.16102 - 0.127776
    right_hole_y = 0.595655
    
    # Step 4: Define the diameter of the holes.
    hole_diameter = 0.072899
    
    # Step 5: Cut out the left and right holes from the rectangular plate.
    plate = plate.faces("+Z").workplane().hole(hole_diameter/2)
    plate = plate.faces("+Z").workplane().hole(hole_diameter/2)
    plate = plate.faces("+Z").workplane().moveTo(left_hole_x, left_hole_y).hole(hole_diameter/2)
    plate = plate.faces("+Z").workplane().moveTo(right_hole_x, right_hole_y).hole(hole_diameter/2)
    
    return plate

# Create the plate and export it as an STL file
result = create_plate().val()
result.exportStl("Const.stl")