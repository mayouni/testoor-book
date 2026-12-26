pub fn total(prices: &[u32]) -> u32 {
    prices.iter().sum()
}

pub fn largest(prices: &[u32]) -> u32 {
    let mut best = prices[0];
    for price in prices {
        if *price > best {
            best = *price;
        }
    }
    best
}

pub fn receipt(prices: &[u32]) -> String {
    format!("total {}, largest {}", total(prices), largest(prices))
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn the_total_of_three_prices() {
        assert_eq!(total(&[4, 10, 6]), 20);
    }

    #[test]
    fn the_total_of_no_price() {
        assert_eq!(total(&[]), 0);
    }
}
