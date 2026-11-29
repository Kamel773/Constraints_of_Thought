import cadquery as cq

# Step 1: Define base dimensions
length = 0.337772
width = 0.75
height = 0.021792
margin = 0.01816
extrude_amount = 0.012  # Small extrusion for the U-shaped sketch

# Step 2: Create the main base
base = cq.Workplane("XY").box(length, width, height)

# Step 3: Define the inner rectangle to subtract (central cutout)
cutout_length = length - 2 * margin
cutout_width = width - margin  # Margin only on the sides and top

# The cutout's center Y is shifted toward the top
cutout_center_y = (width / 2 - cutout_width / 2) - (width / 2 - margin)

# The above line correctly positions the cutout for the U-shape (open at the bottom)

cutout = (
    cq.Workplane("XY")
    .transformed(offset=(0, cutout_center_y, 0))
    .box(cutout_length, cutout_width, height + 0.002)
)

# Step 4: Subtract the cutout from the base to make the U shape
u_shape = base.cut(cutout)

# Step 5: Extrude the U-shaped face by a small amount
# Instead of directly calling workplane on faces (which causes 'No pending wires present'), we need to project the outline of the face and then extrude that wire

# Select the top face (+Z)
top_face = u_shape.faces("+Z").val()

# Make a new workplane on the top face, project the outer wire, and extrude
result = (
    cq.Workplane(obj=top_face)
    .workplane(centerOption="CenterOfMass")
    .add(top_face)
    .wires().toPending()
    .extrude(extrude_amount)
)

# Step 6: Export the result
result.val().exportStl("CoT.stl")
