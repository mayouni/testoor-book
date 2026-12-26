#[test]
fn the_receipt_of_three_prices() {
    assert_eq!(shop::receipt(&[4, 10, 6]), "total 20, largest 10");
}

#[test]
fn the_receipt_of_no_price() {
    assert_eq!(shop::receipt(&[]), "total 0, largest 0");
}
