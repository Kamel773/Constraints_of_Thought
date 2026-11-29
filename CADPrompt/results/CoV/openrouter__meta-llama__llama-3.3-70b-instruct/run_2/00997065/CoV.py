import cadquery as cq

dimensions = {
    'sq_length': 1.1056,
    'sq_width':1.22951,
    'rect_length':1.76342,
    'rect_width': 0.368852,
    'rect_height': 2*0.368852
}

# Create a workplane for the square
sq = cq.Workplane('XY').rect(dimensions['sq_length'], dimensions['sq_width']).extrude(0.122951)

# Create workplanes for the rectangles
left_rect = cq.Workplane('XY').rect(dimensions['rect_length'], dimensions['rect_width']).translate((-dimensions['sq_length']/2- dimensions['rect_width']/2, 0, 0)).extrude(0.122951)
right_rect = cq.Workplane('XY').rect(dimensions['rect_length'], dimensions['rect_width']).translate((dimensions['sq_length']/2- dimensions['rect_width']/2, 0, 0)).extrude(0.122951)

# Union the solids
result = sq.union(left_rect).union(right_rect)

# Export the result as an STL file
result.val().exportStl('CoV.stl')