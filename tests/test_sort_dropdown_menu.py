package tests

import (
    "log"
    "testing"
    "github.com/yourusername/yourproject/browser_setup"
    "github.com/yourusername/yourproject/login"
    "github.com/seleniumhq/selenium"
)

const (
    url          = "http://example.com/products"
    expectedSort = "Z to A"
)

func TestSortDropdownMenu(t *testing.T) {
    driver, err := browser_setup.SetupBrowser()
    if err != nil {
        t.Fatalf("Failed to set up browser: %v", err)
    }
    defer driver.Quit()

    err = driver.Get(url)
    if err != nil {
        t.Fatalf("Failed to navigate to URL: %v", err)
    }

    err = driver.Fullscreen()
    if err != nil {
        t.Fatalf("Failed to set browser to fullscreen: %v", err)
    }

    err = login.PerformLogin(driver)
    if err != nil {
        t.Fatalf("Login failed: %v", err)
    }

    dropdown, err := driver.FindElement(selenium.ByCSSSelector, ".sort-dropdown")
    if err != nil {
        t.Fatalf("Dropdown not found: %v", err)
    }

    err = dropdown.SelectByVisibleText(expectedSort)
    if err != nil {
        t.Fatalf("Failed to select dropdown option: %v", err)
    }

    selectedValue, err := dropdown.GetAttribute("value")
    if err != nil {
        t.Fatalf("Failed to get selected value: %v", err)
    }

    if selectedValue != expectedSort {
        log.Printf("Expected: %s, but got: %s", expectedSort, selectedValue)
    } else {
        log.Println("Sort order is correct.")
    }

    actualSortOrder, err := driver.FindElement(selenium.ByCSSSelector, ".product-list")
    if err != nil {
        t.Fatalf("Failed to find product list: %v", err)
    }

    // Assuming a function to validate the sort order exists
    if !validateSortOrder(actualSortOrder, expectedSort) {
        log.Printf("Sort order does not match expected order: %s", expectedSort)
    } else {
        log.Println("Sort order validation passed.")
    }
}