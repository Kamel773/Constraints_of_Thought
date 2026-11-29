import cadquery as cq

# Parameters
outer_diameter = 1.0  # Example outer diameter, adjust as needed
height1 = 0.242143
height2 = 0.321568
total_height = height1 + height2  # 0.563711
hole_diameter1 = 0.332143
hole_diameter2 = 0.728571

# First half: pipe with smaller hole
tube1 = (
    cq.Workplane("XY")
    .circle(outer_diameter/2)
    .circle(hole_diameter1/2)
    .extrude(height1)
)

# Second half: pipe with larger hole, attached to first half
tube2 = (
    tube1.faces("+Z")
    .workplane()
    .circle(outer_diameter/2)
    .circle(hole_diameter2/2)
    .extrude(height2)
)

# Export as STL
tube2.val().exportStl("CoT_RS.stl")