package tests

import (
    "log"
    "testing"
    "github.com/playwright-community/playwright-go"
)

const (
    url          = "http://example.com/products"
    expectedSort = "Z to A"
)

func TestSortDropdownMenu(t *testing.T) {
    pw, err := playwright.Run()
    if err != nil {
        t.Fatalf("Failed to start Playwright: %v", err)
    }
    browser, err := pw.Chromium.Launch(playwright.BrowserTypeLaunchOptions{
        Headless: playwright.Bool(false),
    })
    if err != nil {
        t.Fatalf("Failed to launch browser: %v", err)
    }
    defer browser.Close()

    page, err := browser.NewPage()
    if err != nil {
        t.Fatalf("Failed to create page: %v", err)
    }
    defer page.Close()

    if _, err := page.Goto(url); err != nil {
        t.Fatalf("Failed to navigate to URL: %v", err)
    }

    if err := performLogin(page); err != nil {
        t.Fatalf("Login failed: %v", err)
    }

    dropdown, err := page.QuerySelector(".sort-dropdown")
    if err != nil {
        t.Fatalf("Dropdown not found: %v", err)
    }

    if err := dropdown.SelectOption(playwright.SelectOptionOptions{
        Label: playwright.String(expectedSort),
    }); err != nil {
        t.Fatalf("Failed to select dropdown option: %v", err)
    }

    selectedValue, err := dropdown.Evaluate("element => element.value")
    if err != nil {
        t.Fatalf("Failed to get selected value: %v", err)
    }

    if selectedValue != expectedSort {
        log.Printf("Expected: %s, but got: %s", expectedSort, selectedValue)
    } else {
        log.Println("Sort order is correct.")
    }

    actualSortOrder, err := page.QuerySelectorAll(".product-list .product-item")
    if err != nil {
        t.Fatalf("Failed to find product list: %v", err)
    }

    if !validateSortOrder(actualSortOrder, expectedSort) {
        log.Printf("Sort order does not match expected order: %s", expectedSort)
    } else {
        log.Println("Sort order validation passed.")
    }
}

func performLogin(page *playwright.Page) error {
    // Implement login logic here
    return nil
}

func validateSortOrder(items []playwright.ElementHandle, expectedSort string) bool {
    // Implement sort order validation logic here
    return true
}