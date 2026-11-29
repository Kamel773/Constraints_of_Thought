import cadquery as cq

# Parameters
outer_diameter = 0.503822
outer_radius = outer_diameter / 2
height = 0.75
inner_diameter = 0.426316
inner_radius = inner_diameter / 2
hollow_depth = 0.710526
rod_diameter = 0.05921
rod_radius = rod_diameter / 2
rod_length = 0.631579
rod_margin_top = 0.049342

# 1. Sketch base circle for outer surface at z=0
bucket = cq.Workplane('XY').circle(outer_radius)

# 2. Extrude outer circle vertically to form main body
bucket = bucket.extrude(height)

# 3. Sketch concentric inner circle at z=0
# 4. Cut inner circle downwards to hollow the cylinder
bucket = bucket.faces('>Z').workplane().circle(inner_radius)
bucket = bucket.cutBlind(-hollow_depth)

# 5. Create rod as horizontal cylinder (handle)
rod = cq.Workplane('YZ').center(0, 0).circle(rod_radius).extrude(rod_length, both=True)

# 6. Position rod: passes through both sides, centered in y, near the top
rod_z = height - rod_margin_top - rod_radius
rod = rod.translate((0, 0, rod_z))

# Combine bucket and rod
result = bucket.union(rod)

# Export as STL
result.val().exportStl("Const.stl")