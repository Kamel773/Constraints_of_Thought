import cadquery as cq

# Create a workplane
result = (cq.Workplane('XY')
    # Create circles
    .moveTo(0.848067/2, 0.197368/2).circle(0.157782/2)
    .union(cq.Workplane('XY').moveTo(0.848067/2,-0.197368/2).circle(0.157782/2))
    .union(cq.Workplane('XY').moveTo(-0.848067/2, 0.197368/2).circle(0.196626/2))
    .union(cq.Workplane('XY').moveTo(-0.848067/2,-0.197368/2).circle(0.196626/2))
)

# Create rectangle and extrude
rect = (cq.Workplane('XY').rect(0.848067, 0.197368).extrude(1))

# Perform union operation after creating the rectangle
result = result.union(rect)

# Create holes
result = result.faces('>Z').hole(0.094737/2)
result = result.faces('<Z').hole(0.094737/2)

# Export to STL file
result.val().exportStl('CoV.stl')