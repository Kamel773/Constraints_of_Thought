import cadquery as cq

# Create a centered rectangle in the XY plane
length = 0.66788
width = 0.75
height = 0.32847

result = (
    cq.Workplane('XY')
      .rect(length, width, centered=True)
      .extrude(height)
)

# Export the result as an STL file
result.val().exportStl('CoT_RS.stl')
