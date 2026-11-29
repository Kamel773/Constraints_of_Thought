import cadquery as cq

# Parameters
offset = 0.260308
large_r = 0.489821
small_r = 0.319623
height = 0.006808

# Centers of circles
center1 = (0, 0)
center2 = (offset, 0)

# Create main workplane
wp = cq.Workplane('XY')

# Draw two large overlapping circles
shape = (
    wp
    .circle(large_r)
    .center(offset, 0)
    .circle(large_r)
    .center(-offset, 0)  # Move back to origin
)

# Draw two small circles for cutouts
cutouts = (
    cq.Workplane('XY')
    .circle(small_r)
    .center(offset, 0)
    .circle(small_r)
    .center(-offset, 0)  # Move back to origin
)

# Combine: subtract cutouts from shape
result = shape.extrude(height).cut(cutouts.extrude(height))

# Export the result as STL
result.val().exportStl("ToT.stl")