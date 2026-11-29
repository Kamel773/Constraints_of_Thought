import cadquery as cq

# Step 1: Create the base rectangle and extrude
base = (
    cq.Workplane("XY")
    .rect(0.75, 0.5)
    .extrude(0.75)
)

# Step 2: Cut the smaller rectangle from the top face
# The small rectangle is 0.25 long (X), 0.5 wide (Y), centered in X, aligned to top in Y
cut = (
    cq.Workplane("XY")
    .workplane(offset=0.75)  # Move to the top face
    .center(0, 0)  # Centered in X
    .rect(0.25, 0.5)
    .extrude(-0.25)  # Cut downwards
)

# Step 3: Combine
result = base.cut(cut)

# Step 4: Export
result.val().exportStl("ToT.stl")