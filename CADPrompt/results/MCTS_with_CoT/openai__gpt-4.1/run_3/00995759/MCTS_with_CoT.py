import cadquery as cq

# Step 1: Create a 2D rectangle sketch with dimensions 0.75 (length) x 0.5 (width)
length = 0.75
width = 0.5
height = 0.375
semi_diameter = 0.5357
semi_radius = semi_diameter / 2

# Base rectangle centered on XY plane
wp = cq.Workplane("XY").rect(length, width)

# Step 2: Extrude the rectangle to specified height
base = wp.extrude(height)

# Step 3: Sketch a semi-circle on one of the 0.75-unit-long faces (let's pick +Y face)
# The flat edge of the semi-circle will align perfectly with the front (+Y) face
# Position the semi-circle horizontally centered on +Y face, with its flat edge flush
# The center of the semi-circle will be at (0, width/2, height/2)
# We'll create the cut on the +Y face

# Create a workplane on the +Y face
semi_center_y = width / 2
semi_center_z = height / 2

cut = (
    base.faces(">Y")
    .workplane(centerOption="CenterOfMass")
    .center(0, 0)
    .transformed(offset=(0, 0, semi_center_z))
    .center(0, 0)
    .moveTo(0, 0)
    .radiusArc((semi_radius, 0), semi_radius)
    .radiusArc((0, 0), -semi_radius)
    .close()
    .cutBlind(-semi_radius)
)

cut.val().exportStl("MCTS_with_CoT.stl")