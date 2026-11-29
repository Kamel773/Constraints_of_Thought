import cadquery as cq

# Step 1: Create the base rectangle
length = 0.345  # length of the base
width = 0.0024  # width of the base
base = cq.Workplane('XY').rect(length, width).extrude(0.0024)  # marginally extruded by width thickness

# Step 2: Add the small rectangular rod at one corner, pointing upwards
rod_length = 0.00375  # along X
rod_width = 0.0075    # along Y
rod_height = 0.75     # along Z (3x the length of the base)

# Place the rod at one corner (let's choose the lower left corner of the rectangle)
rod = (
    cq.Workplane('XY')
      .workplane(offset=0.0024)  # place on top of the base
      .transformed(offset=(-(length/2)+(rod_length/2), -(width/2)+(rod_width/2), 0))
      .box(rod_length, rod_width, rod_height)
)

# Combine base and rod
result = base.union(rod)

# Export to STL
result.val().exportStl("CoT.stl")