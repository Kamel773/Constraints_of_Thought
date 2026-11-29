import cadquery as cq

# Parameters
outer_diameter = 0.503822
outer_radius = outer_diameter / 2
outer_height = 0.75

inner_diameter = 0.426316
inner_radius = inner_diameter / 2
hollow_depth = 0.710526  # Extrude depth of the hollow (must be < outer_height)

rod_diameter = 0.05921
rod_radius = rod_diameter / 2
rod_length = 0.631579  # Slightly longer than bucket diameter
rod_top_margin = 0.049342  # Distance from top edge to rod center

# Step 1 & 2: Outer cylinder (bucket shell)
outer_cylinder = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .extrude(outer_height)
)

# Step 3 & 4: Inner hollow
inner_hollow = (
    cq.Workplane("XY")
    .workplane(offset=outer_height)  # Move to the top face
    .circle(inner_radius)
    .extrude(-hollow_depth)  # Negative direction: downward
)

# Step 5: Subtract hollow from outer shell
bucket = outer_cylinder.cut(inner_hollow)

# Step 6 & 7: Rod (handle)
rod = (
    cq.Workplane("YZ")
    .center(0, 0)  # (Y, Z) origin
    .circle(rod_radius)
    .extrude(rod_length, both=False)  # Along X axis
)

# Step 8: Position rod so it passes through bucket near the top
rod_z_pos = outer_height - rod_top_margin
rod_x_offset = -rod_length/2  # So the rod is centered on the bucket
rod = rod.translate((rod_x_offset, 0, rod_z_pos))

# Step 9: Union bucket and rod
final_object = bucket.union(rod)

# Export STL
final_object.val().exportStl("Const.stl")