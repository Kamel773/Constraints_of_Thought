import cadquery as cq

# Step 1: Define centers for two overlapping circles
center1 = (0, 0)
center2 = (0.260308, 0)

# Step 2 & 3: Sketch two large circles with the specified radius at respective centers
large_radius = 0.489821
sketch = (
    cq.Workplane("XY")
    .moveTo(*center1).circle(large_radius)
    .moveTo(*center2).circle(large_radius)
)

# Step 4: Make a 2D unioned profile, then extrude to make it a solid
height = 0.006808
solid = sketch.extrude(height)

# Step 5 & 6: Create two cylinders for holes at the same centers & heights
small_radius = 0.319623
hole1 = cq.Workplane("XY").center(*center1).circle(small_radius).extrude(height)
hole2 = cq.Workplane("XY").center(*center2).circle(small_radius).extrude(height)
holes = hole1.union(hole2)

# Step 7: Subtract holes from the extruded solid
result = solid.cut(holes)

# Step 8: Export the result as STL
result.val().exportStl("Const.stl")