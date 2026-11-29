from cadquery import cq

# Define the dimensions
length = 1.5
width = length * 2/3
height = 0.078171
slot_length = 0.085714
slot_start = 0.685714

# Create a new CAD query object
result = cq.Workplane('XY').rect(length, width).extrude(height)

# Sketch a smaller rectangle on the center of the front profile
slot = cq.Workplane('XY').rect(slot_length, height).translate([(length - slot_length) / 2 + slot_start - length / 2, 0])

# Subtractively extrude the smaller rectangle to create a slotted groove
result = result.cut(slot.extrude(-width))

# Export the result as an STL file
result.val().exportStl('ToT.stl')