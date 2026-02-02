"""Utility functions for dimension mapping."""


def _infer_ugrid_dim_name(dim_size, grid):
    """Infer a UGRID dimension name from a dimension size and grid."""
    if dim_size == grid.n_face:
        return "n_face"
    if dim_size == grid.n_node:
        return "n_node"
    if dim_size == grid.n_edge:
        return "n_edge"
    return None


def _map_dims_to_ugrid(ds, _source_dims_dict, grid):
    """Map dataset dimensions to UGRID conventions.
    
    Given a dataset containing variables on an unstructured grid, remaps
    the original dimension names to match UGRID conventions (e.g.,
    "nCell" -> "n_face", "ncols" -> "n_face").
    
    Args:
        ds: Dictionary with 'dims' (dict) and 'data_vars' (dict of DataVariables)
        _source_dims_dict: Dictionary mapping source dimension names to UGRID names
        grid: Grid object with n_face, n_node, n_edge properties
        
    Returns:
        Dictionary with dimensions renamed to UGRID conventions
    """
    # keep only mappings that appear in the dataset
    source_dims = {k: v for k, v in _source_dims_dict.items() if k in ds["dims"]}

    # infer mappings for dataset dimensions not already mapped
    for dim_name, dim_size in ds["dims"].items():
        if dim_name in source_dims:
            continue
        inferred = _infer_ugrid_dim_name(dim_size, grid)
        if inferred:
            source_dims[dim_name] = inferred

    # rename dimensions to follow the UGRID conventions
    new_dims = {}
    for dim_name, dim_size in ds['dims'].items():
        mapped_name = source_dims.get(dim_name, dim_name)
        new_dims[mapped_name] = dim_size
    
    # rename dimensions in data variables
    new_data_vars = {}
    for var_name, var_data in ds['data_vars'].items():
        new_var_dims = []
        for dim in var_data.dims:
            new_var_dims.append(source_dims.get(dim, dim))
        
        from ugrid_mapper.dataset import DataVariable
        new_data_vars[var_name] = DataVariable(tuple(new_var_dims), var_data.values)
    
    return {'dims': new_dims, 'data_vars': new_data_vars}


def open_dataset(grid, data_vars_dict):
    """Open a dataset and map dimensions to UGRID conventions.
    
    Args:
        grid: Grid object defining the mesh topology
        data_vars_dict: Dictionary of variable definitions
                       Format: {var_name: (dims_list, values_list)}
                       
    Returns:
        UxDataset with dimensions mapped to UGRID conventions
    """
    from ugrid_mapper.dataset import DataVariable, UxDataset
    
    # Build initial dataset structure
    dims = {}
    data_vars = {}
    
    for var_name, (var_dims, var_values) in data_vars_dict.items():
        data_vars[var_name] = DataVariable(tuple(var_dims), var_values)
        for i, dim_name in enumerate(var_dims):
            if dim_name not in dims:
                dims[dim_name] = len(var_values)
    
    ds_dict = {'dims': dims, 'data_vars': data_vars}
    
    # Map dimensions to UGRID
    mapped_ds = _map_dims_to_ugrid(ds_dict, grid.source_dims_dict.copy(), grid)
    
    # Create UxDataset
    uxds = UxDataset(
        dims=mapped_ds['dims'],
        data_vars=mapped_ds['data_vars'],
        grid=grid
    )
    
    return uxds
