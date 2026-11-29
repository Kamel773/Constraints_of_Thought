import cadquery as cq

# Dimensions
base_length = 0.345    # length of the main rectangle
base_width = 0.0024    # width of the main rectangle
base_thickness = 0.003 # small thickness for the base (arbitrarily chosen, e.g., 0.003 units)

rod_footprint_x = 0.00375  # width of the rod footprint (X direction)
rod_footprint_y = 0.0075   # depth of the rod footprint (Y direction)
rod_height = 0.75          # height of the rod

# Create the flat base
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_thickness)
)

# Place the rod footprint at one corner (let's use the lower left corner)
# The corner is at (-base_length/2, -base_width/2)
rod_pos_x = -base_length/2 + rod_footprint_x/2
rod_pos_y = -base_width/2 + rod_footprint_y/2

# Add the rod
model = (
    base.faces("<Z")
    .workplane()
    .center(rod_pos_x, rod_pos_y)
    .rect(rod_footprint_x, rod_footprint_y)
    .extrude(rod_height)
)

# Export as STL
model.val().exportStl("MCTS.stl")