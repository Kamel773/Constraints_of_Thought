from cadquery import cq

cq = cq
# Sketch the base of the box
base = cq.Workplane("XY").rect(0.440093, 0.143395).extrude(0.143395)

# Sketch the walls of the box
walls = (
    cq.Workplane("XY")
    .rect(0.440093, 0.143395)
    .fillet(0.017381)
)

# Combine the base and walls to form the open box
box = base.faces(">Z").rect(0.440093, 0.143395).extrude(-0.131228) - walls.extrude(0.131228)

# Translate the box to the center
box = box.translate((0.440093/2 - 0.030417, 0.143395/2 - 0.030417 + 0.001564, 0.143395/2))

# Export the box as an STL file
box.val().exportStl("ToT.stl")