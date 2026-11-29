import cadquery as cq

# Main rectangle dimensions
main_length = 1.5
main_width = 0.413793
main_height = 0.031034

# Cutout rectangle dimensions
cutout_length = (main_length - 1.28276) / 2  # = 0.10862
cutout_width = main_width - 0.31034  # = 0.103453
fillet_radius = 0.025
cutout_depth = main_height + 1  # make sure it cuts through

# Positions: cutouts are symmetrically placed and aligned with plate edges
x_offset = (main_length / 2) - (cutout_length / 2)
y_offset = 0  # centered

# Create main plate
result = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .extrude(main_height)
)

# Function to create a cutout with fillet at two long-edge corners
def cutout_sketch():
    # Make a 2D rectangle on the XY plane
    wp2d = cq.Workplane("XY").rect(cutout_length, cutout_width)
    # Fillet the two corners at the top edge (+Y direction)
    # Since .vertices("+Y") expects a solid or wire, we need to first make a wire from the rectangle
    wire = wp2d.ctx.pendingWires[-1]  # get the last pending wire (rectangle edge)
    # Create an actual face from the wire to allow vertex selection
    face = cq.Workplane("XY").newObject([wire]).close().toPending().toFaces().objects[0]
    # Select the corners on +Y
    verts = [v for v in face.Vertices() if abs(v.Y - (cutout_width/2)) < 1e-6]
    # Build a Workplane with that face as the pending object
    wp2d = cq.Workplane("XY").add(face)
    # Fillet the selected vertices
    wp2d = wp2d.vertices(lambda v: abs(v.Y - (cutout_width/2)) < 1e-6).fillet(fillet_radius)
    # Extrude to make the cutout
    cutout = wp2d.extrude(-cutout_depth)
    return cutout

# Simpler and correct approach: perform 2D fillet before extrusion
# We'll refactor to do so:
def cutout_sketch():
    wp2d = cq.Workplane("XY").rect(cutout_length, cutout_width)
    # Use .vertices("+Y") *before* extrusion, as this works in 2D sketch
    wp2d = wp2d.vertices("+Y").fillet(fillet_radius)
    cutout = wp2d.extrude(-cutout_depth)
    return cutout

# Left cutout
left_cutout = (
    cutout_sketch()
    .translate((-x_offset, y_offset, main_height/2))
)

# Right cutout
right_cutout = (
    cutout_sketch()
    .translate((x_offset, y_offset, main_height/2))
)

# Subtract the two cutouts
result = result.cut(left_cutout).cut(right_cutout)

# Export as STL
result.val().exportStl("CoT.stl")
