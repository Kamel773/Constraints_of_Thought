import cadquery as cq

# Dimensions
outer_diameter = 0.503822
inner_diameter = 0.426316
height = 0.75
hollow_depth = 0.710526
rod_diameter = 0.05921
rod_length = 0.631579
rod_margin_top = 0.049342

# Create the outer cylinder (bucket)
bucket = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)

# Hollow out the inside (not all the way through)
bucket = bucket.faces("<Z").workplane().circle(inner_diameter / 2).extrude(-hollow_depth)

# Calculate rod center height (from bottom)
rod_z = height - rod_margin_top

# Create the handle rod
rod = (
    cq.Workplane("YZ")
    .center(0, rod_z)
    .circle(rod_diameter / 2)
    .extrude(rod_length, both=True)
)

# Combine bucket and rod
assembly = bucket.union(rod)

# Export as STL
assembly.val().exportStl("ToT.stl")