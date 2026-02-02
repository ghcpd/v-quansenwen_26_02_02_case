"""Demonstration script showing the difference before and after the patch."""

from ugrid_mapper import Grid, open_dataset


def test_baseline_behavior():
    """Show baseline behavior with empty source_dims_dict."""
    print("=" * 70)
    print("BASELINE BEHAVIOR (Before Patch)")
    print("=" * 70)
    
    grid = Grid(
        n_face=48602,
        n_node=24602,
        n_edge=73203,
        source_dims_dict={}
    )
    
    data_vars = {
        "psi": (["ncols"], [0.5] * 48602),
        "node_data": (["nvertices"], [1.5] * 24602),
    }
    
    uxds = open_dataset(grid, data_vars)
    
    print(f"\nGrid dimensions:")
    print(f"  n_face: {grid.n_face}")
    print(f"  n_node: {grid.n_node}")
    print(f"  n_edge: {grid.n_edge}")
    
    print(f"\nDataset dimensions:")
    for dim_name, dim_size in uxds.dims.items():
        print(f"  {dim_name}: {dim_size}")
    
    print(f"\nData variables and their dimensions:")
    for var_name, var_data in uxds.data_vars.items():
        print(f"  {var_name}: {var_data.dims}")
    
    print("\n" + "=" * 70)
    print("EXPECTED BEHAVIOR (After Patch)")
    print("=" * 70)
    print("\nAfter applying the patch, dimensions should be:")
    print("  n_face: 48602  (mapped from 'ncols')")
    print("  n_node: 24602  (mapped from 'nvertices')")
    print("\nData variables should use UGRID dimension names:")
    print("  psi: ('n_face',)")
    print("  node_data: ('n_node',)")
    print("=" * 70)


if __name__ == "__main__":
    test_baseline_behavior()
