/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./templates/**/*.html", "./statics/**/*.js"],
  theme: {
    extend: {
      colors: {
        primary: "#1B396A", // Official TecNM Navy Blue
        "primary-hover": "#0f254a", // Darker shade for hover
        "background-light": "#f8fafc",
        "background-dark": "#0f172a",
        secondary: "#D4AF37", // Gold accent often used with TecNM
        "it-blue-dark": "#002b5c",
        "it-blue-vibrant": "#0047ba",
      },
      fontFamily: {
        display: ["Lexend", "sans-serif"],
      },
      borderRadius: { DEFAULT: "0.375rem", lg: "0.5rem", xl: "0.75rem", full: "9999px" },
    },
  },
  plugins: [
    function({ addUtilities }) {
      addUtilities({
        '.bg-institutional-gradient': {
          background: 'linear-gradient(135deg, #002b5c 0%, #0047ba 100%)',
        },
      });
    },
  ],
  darkMode: "class",
}