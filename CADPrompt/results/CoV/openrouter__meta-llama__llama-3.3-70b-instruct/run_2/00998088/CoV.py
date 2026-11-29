import cadquery as cq


def create_cov():
    # Define dimensions
    box_length = 1.5
    box_width =0.413793
    box_height =0.031034
    small_rect_length = (box_length - 1.28276)/2
    small_rect_width = box_width - 0.31034
    fillet_radius = 0.025
    extrude_distance = 0.031034
    
    # Create the initial box
    result = cq.Workplane('XY').box(box_length, box_width, box_height)
    
    # Cut out the small rectangle from the box
    result = result.faces('+Z').workplane().rect(small_rect_length, small_rect_width).cutThruAll()
    
    # Create a workplane at the center of the box
    result = result.faces('+Z').workplane().rect(small_rect_length, small_rect_width).fillet(fillet_radius)
    
    # Extrude the result
    result = result.extrude(extrude_distance)
    
    # Translate the result to the right
    result = result.translate((small_rect_length/2, 0, 0))
    
    # Cut out another small rectangle from the box
    result = result.faces('+Z').workplane().rect(small_rect_length, small_rect_width).cutThruAll()
    
    # Translate the result to the left
    result = result.translate((-small_rect_length, 0, 0))
    
    # Cut out the last small rectangle from the box
    result = result.faces('+Z').workplane().rect(small_rect_length, small_rect_width).cutThruAll()
    
    return result

result = create_cov()
result.val().exportStl('CoV.stl')