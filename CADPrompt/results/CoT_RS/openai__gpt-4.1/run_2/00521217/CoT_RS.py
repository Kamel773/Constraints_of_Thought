import cadquery as cq

# Parameters for the large cylinder
large_cyl_dia = 0.059646
large_cyl_height = 0.750036

# Parameters for the small, long cylinder
small_cyl_dia = large_cyl_dia / 2  # 0.029823
small_cyl_height = large_cyl_height * 5  # 3.75018

# Create the large cylinder
result = cq.Workplane("XY").circle(large_cyl_dia / 2).extrude(large_cyl_height)

# Add the small, long cylinder to the bottom face of the large cylinder
result = result.faces("<Z").workplane() \
    .circle(small_cyl_dia / 2).extrude(-small_cyl_height)

# Export as STL
result.val().exportStl("CoT_RS.stl")