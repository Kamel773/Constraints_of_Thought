import cadquery as cq

# Step 1: Define centers for the two large circles
center1 = (0, 0)
center2 = (0.260308, 0)

# Step 2 & 3: Create two large overlapping circles
radius_large = 0.489821
sketch = (
    cq.Workplane("XY")
    .moveTo(*center1).circle(radius_large)
    .moveTo(*center2).circle(radius_large)
)

# Step 4: Create two smaller circles at the same centers (for cutouts)
radius_small = 0.319623
sketch = (
    sketch
    .moveTo(*center1).circle(radius_small)
    .moveTo(*center2).circle(radius_small)
)

# Step 5: Build the profile: union of two large circles minus union of two small circles
# CadQuery does this naturally by the order of .circle() additions, so we'll use .cut() to subtract the holes
# But since all are in the same sketch, we can use the face wires to cut holes
solid_2d = sketch

# Step 6: Extrude the resulting 2D profile
height = 0.006808
solid_3d = solid_2d.extrude(height)

# Export to STL
solid_3d.val().exportStl("Const.stl")