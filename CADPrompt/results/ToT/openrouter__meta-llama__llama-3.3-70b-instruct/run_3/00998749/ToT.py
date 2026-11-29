from cadquery import cq


def create_open_box():
    # Sketch the base of the box
    base = cq.Workplane('XY').rect(0.440093, 0.143395).extrude(0.143395)
    
    # Sketch the walls of the box on the top surface of the base
    wall_sketch = (
        cq.Workplane('XY')
       .rect(0.440093, 0.143395)
    )
    
    # Extrude the wall sketch upwards to create the walls of the box
    walls = base.faces('>Z').workplane().rect(0.440093, 0.143395).extrude(0.131228)
    
    # Fillet the edges of the walls
    walls = walls.faces().fillet(0.017381)
    
    # Combine the base and walls to form the open box
    open_box = base.union(walls)
    
    # Translate the box to the center with the specified coordinates
    length = 0.721321
    width = 0.440093
    height = 0.143395 + 0.131228
    open_box = open_box.translate((length/2 - 0.030417, width/2 - 0.030417 + 0.001564, height/2))
    
    return open_box

open_box = create_open_box()
print(open_box.val().exportStl('ToT.stl'))