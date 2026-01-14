#implement functions for mediand and standard deviation
#input paramaters: list of times and temp from external api
import statistics


def calculate_median(temperatures):
    """
    Calculate the median of a list of temperatures.
    
    Parameters:
    temperatures (list): A list of temperature values (float or int).
    
    Returns:
    float: The median temperature.
    """
    if not temperatures:
        raise ValueError("The temperature list is empty.")
    
    return statistics.median(temperatures)

def calculate_standard_deviation(temperatures):
    """
    Calculate the standard deviation of a list of temperatures.
    
    Parameters:
    temperatures (list): A list of temperature values (float or int).
    
    Returns:
    float: The standard deviation of the temperatures.
    """
    if not temperatures:
        raise ValueError("The temperature list is empty.")
    
    return statistics.stdev(temperatures)

def analyze_time_series(times, temperatures):
    """
    Analyze a time series of temperatures to find median and standard deviation.
    
    Parameters:
    times (list): A list of time values.
    temperatures (list): A list of temperature values (float or int).
    
    Returns:
    dict: A dictionary containing the median and standard deviation.
    """
    median_temp = calculate_median(temperatures)
    std_dev_temp = calculate_standard_deviation(temperatures)
    #return min max, average, median, standard deviation
    min_temp = min(temperatures)
    max_temp = max(temperatures)
    avg_temp = sum(temperatures) / len(temperatures)
    #return the time for the min and max temp
    min_time = times[temperatures.index(min_temp)]
    max_time = times[temperatures.index(max_temp)]
    

    return {
        'median': median_temp,
        'standard_deviation': std_dev_temp,
        'min': min_temp,
        'max': max_temp,
        'average': avg_temp,
        'min_time': min_time,
        'max_time': max_time
    }