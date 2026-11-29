from cadquery import cq


def create_trapezoidal_prism():
    # Step 1: Create a sketch of an isosceles trapezium with specified dimensions
    base_length = 0.3
    top_length = 0.225
    height = 0.1875
    trapezium = cq.Sketch()
    trapezium.segment((0, height/2), (base_length/2, height/2))
    trapezium.segment((base_length/2, height/2), (top_length/2 + (base_length - top_length)/2, -height/2))
    trapezium.segment((top_length/2 + (base_length - top_length)/2, -height/2), (-top_length/2 + (base_length - top_length)/2, -height/2))
    trapezium.segment((-top_length/2 + (base_length - top_length)/2, -height/2), (-base_length/2, height/2))
    trapezium.close()
    
    # Step 2: Center the trapezium sketch
    centered_trapezium = trapezium
    
    # Step 3: Extrude the trapezium sketch to form the prism
    extrusion_length = 0.75
    prism = cq.Workplane("XY").add(centered_trapezium).extrude(extrusion_length)
    
    # Step 4: Validate the final prism dimensions and orientation
    assert prism.Length() == extrusion_length
    assert prism.faces('<Z').vertices().Val()[0].x == base_length/2
    assert prism.faces('>Z').vertices().Val()[0].x == top_length/2 + (base_length - top_length)/2
    assert abs(prism.vertices().Val()[0].y - height/2) < 0.001
    
    return prism

prism = create_trapezoidal_prism()
result = prism.val()
result.exportStl("Const.stl")