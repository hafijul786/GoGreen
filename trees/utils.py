"""
Carbon Offset Calculation Utility
==================================

This module provides functions for calculating environmental impact metrics
based on actual tree plantation data in the database.

SCIENTIFIC BASIS:
- Average tree CO₂ absorption rate: 21 kg CO₂ per year (industry standard)
- Source: Research from environmental organizations and forestry studies
- This represents a conservative estimate for mature trees in temperate climates

USAGE:
    from trees.utils import calculate_carbon_offset
    
    carbon_data = calculate_carbon_offset()
    print(f"Total CO₂ Offset: {carbon_data['total_kg_per_year']} kg/year")
"""

from django.db.models import Count
from trees.models import Tree


# Carbon offset constants
CO2_ABSORPTION_PER_TREE_PER_YEAR_KG = 21  # kg CO₂ per year per tree
KG_PER_TON = 1000


def calculate_carbon_offset():
    """
    Calculate total carbon offset from all planted trees in the system.
    
    This function:
    1. Queries the database for total count of trees
    2. Multiplies by CO₂ absorption rate per tree per year
    3. Returns formatted data for display
    
    Returns:
        dict: A dictionary containing:
            - total_trees (int): Total number of trees in database
            - total_kg_per_year (float): Total kg of CO₂ offset per year
            - total_tons_per_year (float): Total metric tons of CO₂ offset per year
            - co2_per_tree_per_year (float): CO₂ absorption per tree per year (21 kg)
            - formatted_kg (str): Formatted kg value for display
            - formatted_tons (str): Formatted tons value for display
            
    Example:
        >>> carbon_data = calculate_carbon_offset()
        >>> carbon_data['total_trees']
        150
        >>> carbon_data['total_kg_per_year']
        3150.0
        >>> carbon_data['formatted_tons']
        '3.15 metric tons'
    """
    try:
        # Count total trees in database
        total_trees = Tree.objects.filter(status='alive').count()
        
        # Calculate CO₂ offset in kg per year
        total_kg_per_year = total_trees * CO2_ABSORPTION_PER_TREE_PER_YEAR_KG
        
        # Convert to metric tons (1 ton = 1000 kg)
        total_tons_per_year = total_kg_per_year / KG_PER_TON
        
        # Create response dictionary
        carbon_data = {
            'total_trees': total_trees,
            'total_kg_per_year': total_kg_per_year,
            'total_tons_per_year': round(total_tons_per_year, 2),
            'co2_per_tree_per_year': CO2_ABSORPTION_PER_TREE_PER_YEAR_KG,
            'formatted_kg': f"{total_kg_per_year:,.0f} kg/year",
            'formatted_tons': f"{round(total_tons_per_year, 2)} metric tons/year"
        }
        
        return carbon_data
        
    except Exception as e:
        # Return empty data structure if calculation fails
        print(f"Error calculating carbon offset: {str(e)}")
        return {
            'total_trees': 0,
            'total_kg_per_year': 0,
            'total_tons_per_year': 0,
            'co2_per_tree_per_year': CO2_ABSORPTION_PER_TREE_PER_YEAR_KG,
            'formatted_kg': "0 kg/year",
            'formatted_tons': "0 metric tons/year"
        }


def calculate_carbon_offset_by_location(location_id):
    """
    Calculate carbon offset for trees in a specific location.
    
    Args:
        location_id (int): The ID of the location
        
    Returns:
        dict: Carbon offset data for the specified location
        
    Example:
        >>> carbon_data = calculate_carbon_offset_by_location(1)
        >>> carbon_data['formatted_tons']
        '1.26 metric tons/year'
    """
    try:
        # Count trees in specific location
        trees_in_location = Tree.objects.filter(
            location_id=location_id,
            status='alive'
        ).count()
        
        # Calculate CO₂ offset
        total_kg_per_year = trees_in_location * CO2_ABSORPTION_PER_TREE_PER_YEAR_KG
        total_tons_per_year = total_kg_per_year / KG_PER_TON
        
        carbon_data = {
            'total_trees': trees_in_location,
            'total_kg_per_year': total_kg_per_year,
            'total_tons_per_year': round(total_tons_per_year, 2),
            'co2_per_tree_per_year': CO2_ABSORPTION_PER_TREE_PER_YEAR_KG,
            'formatted_kg': f"{total_kg_per_year:,.0f} kg/year",
            'formatted_tons': f"{round(total_tons_per_year, 2)} metric tons/year"
        }
        
        return carbon_data
        
    except Exception as e:
        print(f"Error calculating carbon offset for location: {str(e)}")
        return {
            'total_trees': 0,
            'total_kg_per_year': 0,
            'total_tons_per_year': 0,
            'co2_per_tree_per_year': CO2_ABSORPTION_PER_TREE_PER_YEAR_KG,
            'formatted_kg': "0 kg/year",
            'formatted_tons': "0 metric tons/year"
        }


def calculate_yearly_carbon_savings(years=1):
    """
    Calculate cumulative carbon savings over multiple years.
    
    Args:
        years (int): Number of years to calculate for (default: 1)
        
    Returns:
        dict: Carbon savings data for specified period
        
    Example:
        >>> carbon_data = calculate_yearly_carbon_savings(5)
        >>> carbon_data['formatted_tons']
        '31.5 metric tons'
    """
    try:
        # Get total annual offset
        annual_data = calculate_carbon_offset()
        
        # Multiply by years
        total_kg = annual_data['total_kg_per_year'] * years
        total_tons = total_kg / KG_PER_TON
        
        carbon_data = {
            'total_trees': annual_data['total_trees'],
            'period_years': years,
            'total_kg': total_kg,
            'total_tons': round(total_tons, 2),
            'co2_per_tree_per_year': CO2_ABSORPTION_PER_TREE_PER_YEAR_KG,
            'formatted_kg': f"{total_kg:,.0f} kg",
            'formatted_tons': f"{round(total_tons, 2)} metric tons"
        }
        
        return carbon_data
        
    except Exception as e:
        print(f"Error calculating yearly carbon savings: {str(e)}")
        return {
            'total_trees': 0,
            'period_years': years,
            'total_kg': 0,
            'total_tons': 0,
            'co2_per_tree_per_year': CO2_ABSORPTION_PER_TREE_PER_YEAR_KG,
            'formatted_kg': "0 kg",
            'formatted_tons': "0 metric tons"
        }
