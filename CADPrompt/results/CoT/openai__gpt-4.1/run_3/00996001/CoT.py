import cadquery as cq

# Parameters
col_width = 0.416667      # Width of each vertical column
mid_width = 0.083333      # Width of the horizontal section
height = 0.475            # Extrusion height
hole_diam = 0.1375        # Diameter of the hole
leg_height = height       # Full height for the 'table legs'

# For simplicity, let's make the U centered at the origin
# Determine total width: 2 columns + middle
total_width = col_width * 2 + mid_width
# Let's choose a reasonable depth for the U (front to back)
depth = col_width

# Create the outer rectangle for the U
outer = cq.Workplane('XY').rect(total_width, depth)
# Create the inner cutout (remove from bottom, leave the 'legs')
# The cutout is (mid_width) wide and goes from bottom up, leaving the horizontal bar
inner_cutout_height = depth - col_width  # leave the top horizontal

# Extrude both outer and inner to full height (height)
outer_extruded = outer.extrude(height)

# The inner 'cut' rectangle, centered at x=0, but shifted DOWN (towards -Y) from the center
y_shift = -(depth/2 - inner_cutout_height/2)  # This centers the inner rectangle in the gap
inner = (
    cq.Workplane('XY')
    .moveTo(0, y_shift)
    .rect(mid_width, inner_cutout_height)
    .extrude(height)
)

# U-shape: subtract inner from outer
u_shape = outer_extruded.cut(inner)

# The top face (horizontal section) is at Z=height (top), select the highest Z face
# Fix: Instead of faces('>Z') or 'Z', select the face with the largest Z coordinate
all_faces = u_shape.faces().vals()
top_face = max(all_faces, key=lambda f: f.Center().z)  # Find face with largest z

# Now wrap the face in a Workplane to do workplane ops
result = (
    cq.Workplane(obj=top_face)
    .workplane(centerOption='CenterOfMass')
    .moveTo(0, 0)  # place hole at center of horizontal bar
    .hole(hole_diam)
)

# Because we drilled into the face only, we need to combine the hole back to the original u_shape
# One simple way is to use the original body and cut the hole through it
result = u_shape.faces().workplane(centerOption='CenterOfMass').moveTo(0,0).hole(hole_diam)

# Export to STL
result.val().exportStl("CoT.stl")
