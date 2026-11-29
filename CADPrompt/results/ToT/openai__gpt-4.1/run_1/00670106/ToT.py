import cadquery as cq

# Create a cylinder with diameter 1.5, height 0.440903, aligned along X-axis
result = cq.Workplane("YZ").circle(1.5/2).extrude(0.440903)

# Export as STL
result.val().exportStl("ToT.stl")