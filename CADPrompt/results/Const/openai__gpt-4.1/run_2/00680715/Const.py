import cadquery as cq

# Step 1: Define outer diameter and height
outer_diameter = 1.5
height = 0.00656

# Step 2: Calculate inner diameter
inner_diameter = outer_diameter - 2 * 0.203459

# Step 3: Create the outer cylinder (solid ring base)
solid = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)

# Step 4: Create the inner cylinder (hole)
hole = cq.Workplane("XY").circle(inner_diameter / 2).extrude(height)

# Step 5: Subtract the inner cylinder from the outer cylinder to create the ring
ring = solid.cut(hole)

# Step 6: Extrude/position the ring along the x-axis so its center aligns with the midpoint of its height
# In CadQuery, extrusions are by default along Z, but the ring is already centered on Z.
# To position the ring so its center is at x=0, y=0, z=height/2, translate it accordingly.
ring = ring.translate((0, 0, height / 2))

# Step 7: Export the result as STL
ring.val().exportStl("Const.stl")