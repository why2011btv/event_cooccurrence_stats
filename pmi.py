import pandas as pd
import numpy as np
import json

def pmi_from_file(filepath, output_file, chunksize=10_000):
    """
    Read the co-occurrence data from a file in chunks and build the PMI matrix.
    Saves the resulting PMI matrix to an output file in CSV format.
    """
    # Create an empty dictionary to store aggregated co-occurrence counts
    co_occurrence_counts = {}
    word_counts = {}

    # Read the file in chunks
    for chunk in pd.read_csv(filepath, header=None, names=['word1', 'word2', 'count'], chunksize=chunksize):
        for index, row in chunk.iterrows():
            try:
                pair = tuple(sorted([row['word1'], row['word2']]))
                count = int(row['count'])
                co_occurrence_counts[pair] = co_occurrence_counts.get(pair, 0) + count
                word_counts[pair[0]] = word_counts.get(pair[0], 0) + count
                word_counts[pair[1]] = word_counts.get(pair[1], 0) + count
            #except ValueError as e:
            except:
                print(f"Error in row {index}: {row}")
                #print(f"Error details: {str(e)}")
                continue
            '''
            pair = tuple(sorted([row['word1'], row['word2']]))
            co_occurrence_counts[pair] = co_occurrence_counts.get(pair, 0) + row['count']
            word_counts[pair[0]] = word_counts.get(pair[0], 0) + row['count']
            word_counts[pair[1]] = word_counts.get(pair[1], 0) + row['count']
            '''

    total_co_occurrences = sum(co_occurrence_counts.values())
    total_word_occurrences = sum(word_counts.values())

    # Calculate PMI for each pair
    pmi_data = []
    for pair, count in co_occurrence_counts.items():
        try:
            pmi = np.log((count / total_co_occurrences) / ((word_counts[pair[0]] / total_word_occurrences) * (word_counts[pair[1]] / total_word_occurrences)))
            pmi_data.append((pair[0], pair[1], pmi))
        except:
            continue

    # Convert the PMI data to a DataFrame
    #pmi_dataframe = pd.DataFrame(pmi_data, columns=['word1', 'word2', 'pmi'])

    # Create the PMI matrix from the data
    #pmi_matrix = pmi_dataframe.pivot_table(index='word1', columns='word2', values='pmi')

    # Save the PMI matrix to a file in CSV format
    #pmi_matrix.to_csv(output_file)
    print("len of pmi_data:", str(len(pmi_data)))
    with open(output_file, "w") as json_file:
        json.dump(pmi_data, json_file)
    
file_path = "verb_cooccur_10.csv"
output_file = "pmi_matrix_10.csv"
pmi_from_file(file_path, output_file)
print(f"PMI matrix saved to {output_file}")