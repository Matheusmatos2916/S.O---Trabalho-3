import random
import time


class FileTableList:
    def __init__(self):
        self.table = []
        self.search_count = 0
        self.comparisons = []


    def insert(self, filename):
        self.table.append(filename)


    def search(self, filename):
        self.search_count += 1
        comp = 0
        for f in self.table:
            comp += 1
            if f == filename:
                self.comparisons.append(comp)
                return True
        self.comparisons.append(comp)
        return False


    def summary(self):
        avg_comp = sum(self.comparisons) / len(self.comparisons) if self.comparisons else 0
        median_comp = sorted(self.comparisons)[len(self.comparisons)//2] if self.comparisons else 0
        return {
            "search_count": self.search_count,
            "avg_comparisons": avg_comp,
            "median_comparisons": median_comp,
        }


class FileTableHash:
    def __init__(self):
        self.table = {}
        self.search_count = 0
        self.comparisons = []


    def insert(self, filename):
        self.table[filename] = True


    def search(self, filename):
        self.search_count += 1
        self.comparisons.append(1)
        return filename in self.table


    def summary(self):
        avg_comp = sum(self.comparisons) / len(self.comparisons) if self.comparisons else 0
        median_comp = sorted(self.comparisons)[len(self.comparisons)//2] if self.comparisons else 0
        return {
            "search_count": self.search_count,
            "avg_comparisons": avg_comp,
            "median_comparisons": median_comp,
        }


class Simulator:
    def __init__(self, num_files=1000, num_dirs=10, file_table_type="list"):
        self.num_files = num_files
        self.num_dirs = num_dirs
        self.file_table_type = file_table_type
        
        # Initialize file table based on type
        if file_table_type == "hash":
            self.file_table = FileTableHash()
        else:
            self.file_table = FileTableList()
        
        # Store generated files and directory structure
        self.files = []
        self.directories = {}
        self.depths = []

    def generate(self):
        """Generate files and directories, and populate the file table"""
        # Generate directory structure
        for i in range(self.num_dirs):
            dir_path = f"dir_{i}"
            self.directories[dir_path] = []
        
        # Distribute files across directories
        files_per_dir = self.num_files // self.num_dirs
        remaining_files = self.num_files % self.num_dirs
        
        file_counter = 0
        for dir_path in self.directories.keys():
            num_files_in_dir = files_per_dir + (1 if remaining_files > 0 else 0)
            remaining_files -= 1
            
            for j in range(num_files_in_dir):
                filename = f"{dir_path}/file_{file_counter}.txt"
                self.files.append(filename)
                self.directories[dir_path].append(filename)
                self.file_table.insert(filename)
                
                # Calculate depth (number of path separators)
                depth = filename.count('/')
                self.depths.append(depth)
                file_counter += 1

    def random_search_tests(self, num_searches):
        """Perform random searches and return statistics"""
        search_times = []
        
        for _ in range(num_searches):
            # Randomly select a file to search
            if self.files:
                target_file = random.choice(self.files)
                
                # Measure search time
                start_time = time.perf_counter()
                found = self.file_table.search(target_file)
                end_time = time.perf_counter()
                
                search_times.append(end_time - start_time)
        
        # Get file table summary
        file_table_summary = self.file_table.summary()
        
        # Calculate average search time
        avg_search_time = sum(search_times) / len(search_times) if search_times else 0
        
        # Add average search time to summary
        file_table_summary["avg_search_time"] = avg_search_time
        
        # Calculate depth statistics
        depth_max = max(self.depths) if self.depths else 0
        depth_avg = sum(self.depths) / len(self.depths) if self.depths else 0
        
        # Estimate memory usage (rough approximation)
        if self.file_table_type == "hash":
            # Hash table: key + value overhead
            approx_mem_bytes = len(self.files) * (50 + 8)  # filename + hash overhead
        else:
            # List: just filenames
            approx_mem_bytes = len(self.files) * 50  # average filename size
        
        # Calculate average operation time (insert + search)
        op_times = []
        if self.files:
            # Sample some operations
            for _ in range(min(100, len(self.files))):
                test_file = f"test_file_{random.randint(0, 1000000)}.txt"
                start = time.perf_counter()
                self.file_table.insert(test_file)
                self.file_table.search(test_file)
                end = time.perf_counter()
                op_times.append(end - start)
        
        avg_op_time = sum(op_times) / len(op_times) if op_times else 0
        
        return {
            "depth_max": depth_max,
            "depth_avg": depth_avg,
            "file_table": file_table_summary,
            "approx_mem_bytes": approx_mem_bytes,
            "avg_op_time": avg_op_time
        }