"""Tests for dimension mapping functionality."""

import pytest
from ugrid_mapper import Grid, open_dataset


class TestDimensionMapping:
    """Test cases for dimension mapping to UGRID conventions."""
    
    def test_basic_dimension_mapping(self):
        """Test mapping with populated source_dims_dict."""
        grid = Grid(
            n_face=100,
            n_node=150,
            source_dims_dict={"nCells": "n_face", "nVertices": "n_node"}
        )
        
        data_vars = {
            "temperature": (["nCells"], [1.0] * 100),
            "elevation": (["nVertices"], [2.0] * 150),
        }
        
        uxds = open_dataset(grid, data_vars)
        
        # Check that dimensions were renamed
        assert "n_face" in uxds.dims
        assert "n_node" in uxds.dims
        assert "nCells" not in uxds.dims
        assert "nVertices" not in uxds.dims
        
        # Check that data variables use new dimension names
        assert uxds.data_vars["temperature"].dims == ("n_face",)
        assert uxds.data_vars["elevation"].dims == ("n_node",)
    
    def test_empty_source_dims_dict(self):
        """Test handling of grids with empty source_dims_dict.
        
        This simulates formats like Exodus where the parser doesn't
        populate dimension mappings.
        """
        grid = Grid(
            n_face=48602,
            n_node=24602,
            n_edge=73203,
            source_dims_dict={}
        )
        
        # Simulate data variables with dimensions that should map by matching sizes
        data_vars = {
            "psi": (["ncols"], [0.5] * 48602),
            "node_data": (["nvertices"], [1.5] * 24602),
        }
        
        uxds = open_dataset(grid, data_vars)
        
        # Dimensions should be mapped based on size matching
        assert "n_face" in uxds.dims
        assert "n_node" in uxds.dims
        assert "ncols" not in uxds.dims
        assert "nvertices" not in uxds.dims

        # Data variables should use UGRID dimension names
        assert uxds.data_vars["psi"].dims == ("n_face",)
        assert uxds.data_vars["node_data"].dims == ("n_node",)
    
    def test_partial_source_dims_dict(self):
        """Test when some but not all dimensions are in source_dims_dict."""
        grid = Grid(
            n_face=100,
            n_node=150,
            n_edge=200,
            source_dims_dict={"known_dim": "n_face"}
        )
        
        data_vars = {
            "var1": (["known_dim"], [1.0] * 100),  # mapped explicitly to n_face
            "var2": (["unknown_dim"], [2.0] * 150),  # should map to n_node by size
        }
        
        uxds = open_dataset(grid, data_vars)
        
        # Known dimension should be mapped
        assert uxds.data_vars["var1"].dims == ("n_face",)
        assert "n_face" in uxds.dims
        assert "known_dim" not in uxds.dims

        # Unknown dimension should be inferred by matching size to grid.n_node
        assert uxds.data_vars["var2"].dims == ("n_node",)
        assert "n_node" in uxds.dims
        assert "unknown_dim" not in uxds.dims
    
    def test_multiple_variables_same_dimension(self):
        """Test multiple variables sharing the same dimension."""
        grid = Grid(
            n_face=50,
            source_dims_dict={"cells": "n_face"}
        )
        
        data_vars = {
            "temperature": (["cells"], [1.0] * 50),
            "pressure": (["cells"], [2.0] * 50),
            "velocity": (["cells"], [3.0] * 50),
        }
        
        uxds = open_dataset(grid, data_vars)
        
        # All variables should use the mapped dimension name
        for var_name in ["temperature", "pressure", "velocity"]:
            assert uxds.data_vars[var_name].dims == ("n_face",)
    
    def test_dimension_not_in_dataset(self):
        """Test that source_dims_dict entries not in dataset are handled."""
        grid = Grid(
            n_face=100,
            source_dims_dict={
                "nCells": "n_face",
                "nonexistent_dim": "n_edge"  # This dim is not in the dataset
            }
        )
        
        data_vars = {
            "temperature": (["nCells"], [1.0] * 100),
        }
        
        uxds = open_dataset(grid, data_vars)
        
        # Should handle missing dimensions gracefully
        assert uxds.data_vars["temperature"].dims == ("n_face",)
        assert "n_edge" not in uxds.dims


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
