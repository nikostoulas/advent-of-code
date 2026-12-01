use std::{cmp::Ordering, collections::HashMap};

pub fn part1(input: String) -> String {
    let nums = parse(&input);
    let sorted_nums = sorted(nums);
    let most_used: Vec<usize> = sorted_nums.iter().take(3).map(|(k, _v)| *k).collect();
    most_used.iter().product::<usize>().to_string()
}

pub fn part2(input: String) -> String {
    let nums = parse(&input);
    let sorted_nums = sorted(nums);
    let least_used: Vec<usize> = sorted_nums.iter().rev().take(3).map(|(k, _v)| *k).collect();
    least_used.iter().product::<usize>().to_string()
}

pub fn sorted(nums: Vec<usize>) -> Vec<(usize, usize)> {
    let mut map: HashMap<usize, usize> = HashMap::new();
    nums.iter().for_each(|n| {
        map.entry(*n).and_modify(|e| *e += 1).or_insert(1);
    });
    let mut array = map.into_iter().collect::<Vec<(usize, usize)>>();

    array.sort_by(|a, b| {
        if a.1 < b.1 {
            Ordering::Greater
        } else {
            Ordering::Less
        }
    });
    array
}

fn parse(input: &str) -> Vec<usize> {
    let nums: Vec<usize> = input
        .split('\n')
        .filter(|s| !s.is_empty())
        .map(|s| s.parse().unwrap())
        .collect();
    nums
}

#[cfg(test)]
mod tests {
    use super::*;
    const INPUT: &str = "57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76";

    #[test]
    fn test_example_part1() {
        let result = part1(INPUT.to_string());
        assert_eq!(result, "186276");
    }

    #[test]
    fn test_example_part2() {
        let result = part2(INPUT.to_string());
        assert_eq!(result, "193050");
    }

    #[test]
    #[cfg(feature = "test_input")]
    fn test_part1_input() {
        assert_eq!(part1(input_file()), "66505852");
    }

    #[test]
    #[cfg(feature = "test_input")]
    fn test_part2_input() {
        assert_eq!(part2(input_file()), "192262290");
    }

    #[cfg(feature = "test_input")]
    fn input_file() -> String {
        let name = file!();
        let basename = std::path::Path::new(name)
            .file_name()
            .unwrap()
            .to_string_lossy()
            .replace(".rs", "");
        std::fs::read_to_string(format!(".data/y2026/{}.txt", basename)).unwrap()
    }
}
