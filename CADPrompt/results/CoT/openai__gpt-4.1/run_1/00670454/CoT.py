import cadquery as cq

# Dimensions
length = 1.125        # X direction
width = 1.5           # Y direction
height = 0.039474     # Z direction (extrude)
hole_dia = 0.059211
inset_x = 0.108553    # inset from left edge (X)
inset_y = 0.098684    # inset from top/bottom edge (Y)

# Create the base rectangle
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Positions for the two holes (relative to the bottom left corner)
hole1_center = ( -length/2 + inset_x,  width/2 - inset_y )   # Top left
hole2_center = ( -length/2 + inset_x, -width/2 + inset_y )   # Bottom left

# Add holes
result = (
    result
    .faces("+Z")
    .workplane()
    .pushPoints([hole1_center, hole2_center])
    .hole(hole_dia)
)

# Export as STL
result.val().exportStl("CoT.stl")
