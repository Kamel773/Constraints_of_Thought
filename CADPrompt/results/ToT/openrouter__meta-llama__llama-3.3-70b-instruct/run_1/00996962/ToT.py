from cadquery import cq

# Create a new CAD query object
result = cq.Workplane("XY").rect(1.5, 1.37143).extrude(0.078171)

# Create a sketch for the slotted groove
groove_sketch = cq.Workplane("XY").rect(0.085714, 0.078171).translate((0.685714 - 0.042857, 0))

# Subtractively extrude the groove through the plate
result = result.cut(groove_sketch.extrude(0.078171, combine=False))

# Export the result as an STL file
result.val().exportStl("ToT.stl")