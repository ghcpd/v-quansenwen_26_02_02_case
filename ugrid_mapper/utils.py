"""Utility functions for dimension mapping."""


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
    keys_to_drop = []
    # obtain all dimensions not present in the original dataset
    for key in _source_dims_dict.keys():
        if key not in ds['dims']:
            keys_to_drop.append(key)
    
    # drop dimensions not present in the original dataset
    for key in keys_to_drop:
        _source_dims_dict.pop(key)
    
    mapped_targets = set(_source_dims_dict.values())
    for dim in set(ds['dims'].keys()) - set(_source_dims_dict.keys()):
        # obtain dimensions that were not parsed in source_dims_dict and attempt to match to a grid element
        dim_size = ds['dims'][dim]
        inferred = None
        if dim_size == grid.n_face:
            inferred = 'n_face'
        elif dim_size == grid.n_node:
            inferred = 'n_node'
        elif dim_size == grid.n_edge:
            inferred = 'n_edge'

        if inferred is not None and inferred not in mapped_targets:
            _source_dims_dict[dim] = inferred
            mapped_targets.add(inferred)

    # Possible Issue: https://github.com/UXARRAY/uxarray/issues/610

    # rename dimensions to follow the UGRID conventions
    new_dims = {}
    for dim_name, dim_size in ds['dims'].items():
        if dim_name in _source_dims_dict:
            new_dims[_source_dims_dict[dim_name]] = dim_size
        else:
            new_dims[dim_name] = dim_size
    
    # rename dimensions in data variables
    new_data_vars = {}
    for var_name, var_data in ds['data_vars'].items():
        new_var_dims = []
        for dim in var_data.dims:
            if dim in _source_dims_dict:
                new_var_dims.append(_source_dims_dict[dim])
            else:
                new_var_dims.append(dim)
        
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
